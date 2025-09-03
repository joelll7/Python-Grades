def average_scores(scores:list[int])->float:
    avg = 0
    count = 0
    for score in scores:
        avg = avg + score
        count = count + 1
    avg = avg/count
    return(avg)

def pass_fail(score)->str:
    if score > 60:
        return("pass")
    else:
        return("fail")
    
def analyze_scores(scores)->None:
    for score in scores:
        verdict = pass_fail(score)
        print(f"Score {score} -> {verdict}")


if __name__ == "__main__":
    scores = [95,82,67,54,100,73]
    
    print("All scores:", scores)
    print("Class average:", average_scores(scores))
    print()

    analyze_scores(scores)