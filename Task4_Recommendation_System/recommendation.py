from difflib import get_close_matches

movies = {

    "Interstellar":{
        "genre":["Sci-Fi","Adventure"],
        "rating":9.0
    },

    "Inception":{
        "genre":["Sci-Fi","Action"],
        "rating":8.8
    },

    "The Dark Knight":{
        "genre":["Action","Crime"],
        "rating":9.0
    },

    "The Martian":{
        "genre":["Sci-Fi","Adventure"],
        "rating":8.4
    },

    "3 Idiots":{
        "genre":["Comedy","Drama"],
        "rating":8.5
    },

    "Dangal":{
        "genre":["Drama","Sports"],
        "rating":8.4
    },

    "Your Name":{
        "genre":["Romance","Animation"],
        "rating":8.4
    }
}

print("="*45)
print("      MOVIE RECOMMENDATION SYSTEM")
print("="*45)

fav=input("Enter your favourite movie: ")

match=get_close_matches(fav,movies.keys(),n=1)

if not match:
    print("Movie not found.")
    exit()

movie=match[0]

genre=movies[movie]["genre"]

recommend=[]

for name,data in movies.items():

    if name==movie:
        continue

    score=len(set(genre)&set(data["genre"]))*2+data["rating"]

    recommend.append((score,name))

recommend.sort(reverse=True)

print("\nBecause you liked:",movie)
print("\nRecommended Movies:\n")

for _,name in recommend[:5]:
    print(f"{name}  | Rating: {movies[name]['rating']} | Genre: {', '.join(movies[name]['genre'])}")
