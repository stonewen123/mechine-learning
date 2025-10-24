from math import log


def cal_shannon_ent(dataset):
    """
    计算熵
    """
   
    num_entries = len(dataset)   
    labels_counts = {}
    for feat_vec in dataset:   #[1, 1, 'yes']   [1,1, 'yes']  [1, 0, 'no']  [0, 1, 'no']  [0, 1, 'no']
      
        current_label = feat_vec[-1]
        if current_label not in labels_counts.keys(): 
            labels_counts[current_label] = 0
        labels_counts[current_label] += 1 

        print("类别统计：", labels_counts)  
    # 4. 计算香农熵
    shannon_ent = 0.0
  
    for key in labels_counts: 
       
        prob = float(labels_counts[key])/num_entries  
       
        shannon_ent -= prob*log(prob, 2)   
    # 5. 返回计算得到的熵值
    return shannon_ent


def create_dataSet():

    dataset = [[1, 1, 'yes'],[1,1, 'yes'],[1, 0, 'no'],[0, 1, 'no'],[0, 1, 'no']]
    labels = ['no suerfacing', 'flippers']
    return dataset, labels


dataset, labels = create_dataSet()
#print(cal_shannon_ent(dataset))


def split_dataset(dataset, axis, value):

    ret_dataset = [] 
    for feat_vec in dataset: 
        if feat_vec[axis] == value:
            
            reduced_feat_vec = feat_vec[:axis]   
            reduced_feat_vec.extend(feat_vec[axis+1:])  
            ret_dataset.append(reduced_feat_vec)
    return ret_dataset 


dataset_test = [
    [1, 'sunny', 'yes'],
    [1, 'rainy', 'no'],
    [0, 'sunny', 'yes']
]


result = split_dataset(dataset_test, 0, 1)   #[['sunny', 'yes']  ,  [ 'rainy', 'no']],
#print(result)


def choose_best_feature_split(dataset):
    """
    选择信息增益最大的特征索引，作为本轮划分的最优特征。

    参数：
        dataset: 数据集（二维列表，每行一条样本，最后一列是标签）
    返回：
        best_feature: 最优特征的索引位置
    """
    # 1. 计算特征总数（最后一列是标签，不算特征）
    num_features = len(dataset[0])-1    #2
    # 2. 计算原始数据集的熵（未划分前的不确定性）
    base_entropy = cal_shannon_ent(dataset)
    # 3. 初始化“最大信息增益”和“最佳特征”
    best_info_gain = 0.0
    best_feature = 1
    # 4. 遍历每一个特征，计算它的信息增益
    for i in range(num_features):    #num_features=2,range(2)=(0,1)
        # 4.1 提取出该特征所有样本的取值列表
        feat_list = [example[i] for example in dataset]    # [1, 'sunny', 'yes'] i=0  
        print(feat_list)
        #这是一个列表推导式的写法
        #等价于:
        #feat_list = []
        #for example in dataset:        # [1, 'sunny', 'yes'] i=1----sunny       [1, 'rainy', 'no'],------rainy   [0, 'sunny', 'yes']-----rainy   [sunny,rainy,sunny]
        #    feat_list.append(example[i])
        # 4.2 获取该特征的所有唯一取值,转换为set集合，自动去重
        unique_val = set(feat_list) #[sunny,rainy,sunny]
        print(unique_val)  #(sunny,rainy)
        # 4.3 计算该特征划分后的“加权平均熵”
        new_entropy = 0.0
        for value in unique_val:
            # 按照该特征的某个取值划分数据集
            sub_dataset = split_dataset(dataset, i, value) 
             # 计算该子集占整个数据集的比例
            prob = len(sub_dataset)/float(len(dataset))
            new_entropy += prob*cal_shannon_ent(sub_dataset)
        # 4.4 计算该特征的信息增益
        info_gain = base_entropy-new_entropy
        if (info_gain > best_info_gain):
            best_info_gain = info_gain
            best_feature = i
    return best_feature

loan_data = [
    


    ['高', '有工作', '良好', 'yes'],
    ['高', '无工作', '一般', 'no'],
    ['中', '有工作', '良好', 'yes'],
    ['低', '有工作', '差', 'no'],
    ['低', '无工作', '一般', 'no'],
    ['高', '有工作', '差', 'yes'],
    ['中', '无工作', '良好', 'yes'],
    ['低', '有工作', '良好', 'yes']
]

print(choose_best_feature_split(loan_data))