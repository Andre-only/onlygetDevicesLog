#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# @Time:2025/5/9
# @Author:Andre
from utils import logger

mac='3D3F'#设备mac D0C9079BCE3A
logger.get_com_log('12',115200,mac,True)#串口，波特率