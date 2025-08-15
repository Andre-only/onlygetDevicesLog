#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# @Time:2024/8/9
# @Author:Andre
from utils import logger
mac='244E'#设备mac
logger.get_com_log('6',115200,mac)#串口，波特率  18