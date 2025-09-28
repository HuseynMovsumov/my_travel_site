# tours_new/seo_mixins.py
from django.utils.safestring import mark_safe

class SEOMixin:
    """Базовый миксин для SEO-оптимизации"""
    meta_title = None
    meta_description = None
    meta_keywords = None
    og_image = None
    
    def get_meta_title(self):
        return self.meta_title or getattr(self.object, 'meta_title', None) or getattr(self.object, 'title', '')
    
    def get_meta_description(self):
        return self.meta_description or getattr(self.object, 'meta_description', None) or getattr(self.object, 'short_description', '')
    
    def get_meta_keywords(self):
        return self.meta_keywords or getattr(self.object, 'meta_keywords', None) or ''
    
    def get_og_image(self):
        return self.og_image or getattr(self.object, 'image', None)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'meta_title': self.get_meta_title(),
            'meta_description': self.get_meta_description(),
            'meta_keywords': self.get_meta_keywords(),
            'og_image': self.get_og_image(),
            'canonical_url': self.request.build_absolute_uri(self.request.path),
        })
        return context

class SchemaOrgMixin:
    """Миксин для структурированных данных Schema.org"""
    def get_schema_data(self):
        return {}
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['schema_data'] = self.get_schema_data()
        return context