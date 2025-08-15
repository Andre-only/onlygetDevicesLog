#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# @Time:2024/8/9
# @Author:Andre
import logging
import sys,os
import time
import threading

sys.path.append(r'E:\install\python\Lib\site-packages')
import serial
from setting import logger_setting
import datetime
from datetime import date,timedelta

def get_devices_logger(log_file,log_time_name):
    logger = logging.getLogger(__name__)
    if len(logger.handlers) == 0:
        logger.setLevel(level=logging.INFO)
        handler = logging.FileHandler('%s%s' % (log_file, log_time_name+logger_setting.LOGGER_FILE_NAME))
        handler.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s  %(message)s')
        handler.setFormatter(formatter)
        handler.encoding = 'utf-8'
        console = logging.StreamHandler()
        console.setLevel(logging.INFO)
        console.setFormatter(formatter)
        logger.addHandler(handler)
        logger.addHandler(console)
    return logger

def get_com_log(com_port,com_btl,dk,Hex=False):
    func = ComLogGet
    if Hex:
        func=ComLogGet_Hex
    thread_list = []
    t1 = threading.Thread(target=func,args=(com_port,com_btl,dk))
    t1.setDaemon(True)
    thread_list.append(t1)
    t2 = threading.Thread(target=get_runOut)
    thread_list.append(t2)
    for T_one in thread_list:
        T_one.start()
    t2.join()

def ComLogGet(com_port,com_btl,dk):
    #读取模组打印log
    # log_file = f'{logger_setting.LOGGER_FILE_PATH}/{dk}/COM{com_port}/'
    # if not os.path.exists(log_file):
    #     print('文件夹不存在，需创建文件夹')
    #     os.makedirs(log_file)
    # now = datetime.datetime.now()
    # now_time = datetime.datetime.strftime(now, "%Y%m%d")
    # Loggera = get_devices_logger(log_file, now_time)
    Loggera = check_log_file_exist(com_port,dk)
    while True:
        try:
            ser = serial.Serial(port='COM' + com_port, baudrate=com_btl, parity=serial.PARITY_ODD, stopbits=serial.STOPBITS_TWO,
                                bytesize=serial.SEVENBITS)
            while True:
                data = str(ser.readline(), 'utf-8').replace('\n', '').replace('\r', '').replace('<-- ', '').replace('-->', '')
                if len(data) != 0:
                    Loggera.info(data)
        except:
            pass

def ComLogGet_Hex(com_port,com_btl,dk):
    #读取模组打印log-十六进制
    Loggera = check_log_file_exist(com_port,dk)
    while True:
        try:
            ser = serial.Serial(port='COM' + com_port, baudrate=com_btl, timeout=0.5)
            while True:
                data = ser.read(1024)
                if len(data) != 0:
                    #转成·十六进制显示，每两个指令之间空一格
                    data = data.hex()
                    data = ' '.join([data[i:i+2] for i in range(0, len(data), 2)])
                    Loggera.info(data)
        except:
            pass

def check_log_file_exist(com_port,dk):
    #检查log文件是否存在
    log_file = f'{logger_setting.LOGGER_FILE_PATH}/{dk}/COM{com_port}/'
    if not os.path.exists(log_file):
        print('文件夹不存在，需创建文件夹')
        os.makedirs(log_file)
    now = datetime.datetime.now()
    now_time = datetime.datetime.strftime(now, "%Y%m%d")
    Loggera = get_devices_logger(log_file, now_time)
    return Loggera

def get_runOut():
    #主线程来控制子线程退出
    start_time=int(time.time())
    start_tomorrow = (date.today() + timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S")
    print(start_tomorrow)
    tomorrowArray = time.strptime(start_tomorrow, "%Y-%m-%d %H:%M:%S")
    tomorrowstamp = int(time.mktime(tomorrowArray))
    print(tomorrowstamp)
    num_sleep = tomorrowstamp - start_time
    print(num_sleep)
    time.sleep(num_sleep)