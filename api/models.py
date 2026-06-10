from django.db import models

class projects(models.Model):
    project_name = models.CharField(max_length=100)
    project_description = models.TextField()
    project_image = models.ImageField(upload_to='project_images/')


    def __str__(self):
        return self.project_name

    
class myprofile(models.Model):
    name = models.CharField(max_length=100)
    about_me = models.TextField()
    skills = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)
    education = models.CharField(max_length=100)
    github = models.CharField(max_length=100)
    linkedin = models.CharField(max_length=100)
    twitter = models.CharField(max_length=100)
    instagram = models.CharField(max_length=100)
    facebook = models.CharField(max_length=100)
    
    profile_image = models.ImageField(upload_to='profile_images/')    

    def __str__(self):
        return self.name

    def _format_social_url(self, handle, base_url):
        if not handle:
            return ''
        handle = handle.strip()
        if handle.startswith('http://') or handle.startswith('https://'):
            return handle
        handle = handle.lstrip('@').strip('/')
        return f'{base_url}{handle}'

    @property
    def github_url(self):
        return self._format_social_url(self.github, 'https://github.com/')

    @property
    def linkedin_url(self):
        return self._format_social_url(self.linkedin, 'https://www.linkedin.com/in/')

    @property
    def twitter_url(self):
        return self._format_social_url(self.twitter, 'https://twitter.com/')

    @property
    def instagram_url(self):
        return self._format_social_url(self.instagram, 'https://www.instagram.com/')

    @property
    def facebook_url(self):
        return self._format_social_url(self.facebook, 'https://www.facebook.com/')


class message(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    message = models.TextField()

    def __str__(self):
        return self.name
        

