import logging
import sys

def get_logger(name):
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        
        # [레벨] 시간 [파일명:라인] (메서드명) - 메시지
        # %(levelname)s  : 로그 레벨 (INFO, ERROR 등)
        # %(asctime)s    : 시간
        # %(filename)s   : 파일명 (예: 01-cli-llm-answer.py)
        # %(lineno)d     : 라인 번호
        # %(funcName)s   : 메서드(함수) 이름
        # %(message)s    : 실제 로그 내용
        log_format = '[%(levelname)5s ] %(asctime)s [%(filename)s:%(lineno)d] %(funcName)s - %(message)s'
        
        formatter = logging.Formatter(log_format, datefmt='%Y-%m-%d %H:%M:%S')
        
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)
    
    return logger