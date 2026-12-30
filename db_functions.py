from os import environ
from supabase import create_client, Client
from dotenv import load_dotenv


def db(table: str, column: str='', value: str=''):
    load_dotenv()
    url = environ.get('SUPABASE_URL')
    key = environ.get('SUPABASE_PUBLISHABLE_KEY')
    supabase: Client = create_client(str(url), str(key))
    retdata = 'error'
    read: bool = True

    if column != '' and value != '':
        read = False

    if read:
        retdata = supabase.table(table).select('*').execute()

    elif column != '' and value != '':
        retdata = supabase.table(table).insert({f'{column}': f'{value}'}).execute()

    return retdata