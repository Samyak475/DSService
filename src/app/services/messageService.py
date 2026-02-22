from utils.MessageUtil import MessageUtil
from services.LLMService import LLMService

class messageService:
    def __init__(self):
        self.messageUtil = MessageUtil()
        self.LLMService = LLMService()

    def process_message(self,message):
        if  self.messageUtil.isBankSms(message) :
          return  self.LLMService.runLLM(message)
        else :
            return None