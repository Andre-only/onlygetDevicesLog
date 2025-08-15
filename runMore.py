#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# @Time:2024/8/9
# @Author:Andre
#同时抓多个设备的log
import os
import threading

files = ["run_one.py","run_two.py"]#,'run_five.py' "run_one.py", "run_two.py", 'run_three.py','run_four.py'
def run_py(f,a):
    print(f)
    print(os.system("python " + f))

T_nums=[]
for f_one in files:
    t=threading.Thread(target=run_py,args=(f_one,''))
    T_nums.append(t)
for t_num in range(len(T_nums)):
    T_nums[t_num].start()