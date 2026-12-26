class PostAPI:
    def __init__(self,request):
        self.request=request
        self.response=None

    def get_call(self,post_id):
        self.response=self.request.get(f"/posts/{post_id}")
        return self.response    