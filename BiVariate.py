def quanQualSplit(dataset):
        quan=[]
        qual=[]
        for columnName in dataset.columns:
            if(dataset[columnName].dtype=='O'):
                qual.append(columnName)
            else:
                quan.append(columnName)
        return quan,qual


def dataPreProcessing(dataset):
    import numpy as np
    import pandas as pd
    from sklearn.impute import SimpleImputer
    quan,qual=quanQualSplit(dataset)
    quanImputer=SimpleImputer(missing_values=np.nan,strategy='mean')
    qualImputer=SimpleImputer(missing_values=np.nan,strategy='most_frequent')
    quanImputer.fit(dataset[quan])
    qualImputer.fit(dataset[qual])
    dataset[quan]=pd.DataFrame(quanImputer.transform(dataset[quan]),columns=quan,index=dataset.index)
    dataset[qual]=pd.DataFrame(qualImputer.transform(dataset[qual]),columns=qual,index=dataset.index)
    dataset.to_csv("Processed_data.csv")