from pandas import DataFrame
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics.pairwise import euclidean_distances

# Function to recommend movies given a new (unseen) movie
def recommend_new_movie(year, score, movies, top_n=3):
    scaler = MinMaxScaler()
    df = DataFrame(list(movies.find({})))
    df[['year_scaled', 'score_scaled']] = scaler.fit_transform(df[['year', 'score']])
    # Normalize new movie features using the same scaler
    new_movie_scaled = scaler.transform([[year, score]])
    # Calculate Euclidean distances to all existing movies
    distances = euclidean_distances(df[['year_scaled', 'score_scaled']], new_movie_scaled).flatten()
    # Attach distances and get top recommendations
    df['distance'] = distances
    recommendations = df.sort_values(by='distance').head(top_n)
    return recommendations[['title', 'year', 'score']]
