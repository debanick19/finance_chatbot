def print_schema(df):
    print(df.dtypes)


def print_nulls(df):
    print(df.isnull().sum())


def print_samples(df, n=5):
    print(df.head(n))
