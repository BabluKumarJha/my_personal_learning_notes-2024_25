import load_data


data = load_data.load_data('train.csv')
clean_data = load_data(data)
print(clean_data)