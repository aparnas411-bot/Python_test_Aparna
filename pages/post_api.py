class PostAPI:
    def __init__(self,api_context):
        self.context=api_context
        self.response=None

    def get_call(self,post_id,url):
        self.response=self.context.get(f"/{url}/{post_id}")
        print(self.response)
        return self.response    