from db_functions import db
from random import randint


def vod(generate: bool = False, translation: str = 'kjv', ref: str = 'John3:16'):
    retvod = ''

    if generate:
        retvod = db(table='VOD', column='id', value='1')

    else:
        retvod = db(table='VOD', column='id', value='1')

    return retvod