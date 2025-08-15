#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# @Time:2024/8/9
# @Author:Andre
from utils import logger

mac='2976'#设备mac D0C9079BCE3A
logger.get_com_log('12',921600,mac)#串口，波特率