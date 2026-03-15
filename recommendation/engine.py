from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from products.models import Product

def get_recommendations(product_id, top_n=5):
    try:
        products = list(Product.objects.all())
        if not products:
            return []
            
        texts = [f"{p.category} {p.description}" for p in products]
        
        vectorizer = TfidfVectorizer(stop_words='english')
        tfidf_matrix = vectorizer.fit_transform(texts)
        
        cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
        
        product_indices = {p.id: i for i, p in enumerate(products)}
        if product_id not in product_indices:
            return []
            
        idx = product_indices[product_id]
        sim_scores = list(enumerate(cosine_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # exclude the product itself
        sim_scores = sim_scores[1:top_n+1]
        
        product_ids = [products[i[0]].id for i in sim_scores]
        return Product.objects.filter(id__in=product_ids)
        
    except Exception as e:
        print(f"Error in recommendation engine: {e}")
        return []
