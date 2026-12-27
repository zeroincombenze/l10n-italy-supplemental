# -*- coding: utf-8 -*-
#
# Copyright 2016-26 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# Contributions to development, thanks to:
# * Antonio Maria Vigliotti <antoniomaria.vigliotti@gmail.com>
#
# License LGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
from . import models
from . import wizard
from . import post_install
from .post_install import update_template_ref_post, update_template_ref
from ._check4deps_ import check_4_depending
