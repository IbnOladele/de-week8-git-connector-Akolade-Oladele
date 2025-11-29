import logging

logging.basicConfig(level=logging.INFO, filename='github_connector.log', filemode='w', format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)