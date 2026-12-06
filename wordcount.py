#----语料词频统计器----
#作用：输入一串词，统计每个词出现几次，去重，输出
#step1 统计函数
def count_words(text):
    words=text.replace(","," ").split()
    freq={}
    for word in words:
        if word in freq:
            freq[word]+=1
        else:
            freq[word]=1
    return freq
#step2 输出函数
def show_result(freq):
    print("====统计结果====")
    print("一共有",len(freq),"个不同的词\n")
    for word in freq:#遍历字典，拿到每个词（key）
        print(word,"出现",freq[word],"次")

#主程序，让工具跑起来
text=input("您好,请输入您想统计的文本,用,号隔开：")
result=count_words(text)
show_result(result)
