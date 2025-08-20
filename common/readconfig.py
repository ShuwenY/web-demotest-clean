#!/usr/bin/env python3
# -*- coding:utf-8 -*-
from config.conf import settings

class Ini:
    @property
    def url(self):
        return settings.url

ini = Ini()
