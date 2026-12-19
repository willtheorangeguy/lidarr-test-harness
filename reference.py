from client import *
config=next(i for i in api('indexer/schema') if i['implementation']==os.getenv('INDEXER_IMPLEMENTATION','QuartzIndexer'))
config.update(name='Quartz',enableRss=False,enableAutomaticSearch=False,enableInteractiveSearch=True)
for field in config['fields']:
    if field['name']=='baseUrl':
        field['value']='http://runner:8091'
    if field['name']=='apiKey':
        field['value']='fixture'
api('indexer',config)
(exchange/'search').unlink(missing_ok=True)
