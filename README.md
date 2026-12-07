# 语料词频统计器

处理一段文本，统计每个词出现的次数，自动去重，按次数输出。

## 怎么用
在命令行运行：
python wordcount.py
然后输入文本，词之间用逗号或空格隔开。

## 示例
输入：
apple word apple pear peach pear apple play happy

输出：
一共 6 个不同的词
apple 出现 3 次
pear 出现 2 次
...

## 说明
Python 基础项目，练习字典统计、函数拆分、字符串处理。
V2.0升级：支持读取TXT文件，可处理真实语料文本（open/read/UTF-8编码）。
