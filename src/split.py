import pandas as pd



def split_data(data:pd.DataFrame,train_size:float=0.8):

    if not 0 < train_size < 1:
        raise ValueError('train_size must be between 0 and 1')


    cutoff=data['Time'].quantile(train_size)

    train=data[data['Time']<=cutoff]

    test=data[data['Time']>cutoff]

    return train,test

