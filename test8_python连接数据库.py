# python连接数据库 --可以操作数据库，比如批量创建数据
# 查询的sql例子：
# import pymysql                  # 导入pymysql包
# conn = pymysql.connect(host='150.158.78.234', user='root', passwd='wang;325', db='test1')
# cur = conn.cursor()             # 获取游标
# sql = 'select * from product'   # 定义一个sql语句
# cur.execute(sql)                # 执行sql语句
# # 获取数据，fetchone获取一条数据，fetchall获取全部数据
# data = cur.fetchall()           # 获取sql返回的所有数据然后赋值给data
# # print(data)
# for i in data:                  # for循环这个元组里的所有内容
#     print(i)
# cur.close()                     # 关闭游标
# conn.close()                    # 关闭数据库



# python连接数据库
# 新增、删除，修改操作时，需要用到 ：conn.commit()：提交当前事务到数据库
# 新增的例子：
# import pymysql                                              # 导入pymysql包
# import random
# conn = pymysql.connect(host='150.158.78.234', user='root', passwd='wang;325', db='test1')
# cur = conn.cursor()                                         # 获取游标
#
# for i in range(21, 101):
#     product_list = ['奶茶', '面包', '牛奶', '酸奶', '可乐']
#     product_name = random.choice(product_list)                      # 随机从列表中选择一个商品
#     category_id_list = ['c001', 'c002', 'c003', 'c004', 'c005']
#     category_id = random.choice(category_id_list)                   # 随机从列表中选择一个分类id
#     price = random.choice(range(2000,5000))                         # 随机生成价格
#     sql = "INSERT INTO product(pid,pname,price,category_id)VALUES({0},'{1}',{2},'{3}')".format(i, product_name,price,category_id)   # 定义一个sql语句
#     print(sql)
#     cur.execute(sql)                                        # 执行sql语句
#     conn.commit()                                           # 提交当前事务到数据库
#     print('插入：', cur.rowcount, '条数据')                   # rowcount:返回数据条数或影响行数
#
# cur.close()                                                 # 关闭游标
# conn.close()                                                # 关闭数据库


# python连接数据库
# 新增、删除，修改操作时，需要用到 ：conn.commit()：提交当前事务到数据库
# 删除的例子：
import pymysql                                              # 导入pymysql包
conn = pymysql.connect(host='150.158.78.234', user='root', passwd='wang;325', db='test1')
cur = conn.cursor()                                         # 获取游标
sql = "delete from product where pid >= 14"   # 定义一个sql语句
cur.execute(sql)                                        # 执行sql语句
conn.commit()                                           # 提交当前事务到数据库
print('删除：', cur.rowcount, '条数据')                   # rowcount:返回数据条数或影响行数
cur.close()                                             # 关闭游标
conn.close()                                            # 关闭数据库


