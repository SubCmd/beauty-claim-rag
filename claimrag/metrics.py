def precision_recall(actual, predicted, positive):
    """positive 라벨 기준 (정밀도, 재현율)을 돌려준다.
    precision : 모델이 위험하다고 판단한 것 중 실제 위험한 비율
    recall : 실제 위험한 것 중 모델이 위험하다고 찾아낸 비율
    """

    # 예외처리
    if len(actual) != len(predicted):
        raise ValueError("actual과 predcited의 길이가 다릅니다.")

    tp = 0
    fp = 0
    fn = 0

    for a, p in zip(actual, predicted):
        if a == positive and p == positive:
            tp += 1
        elif a != positive and p == positive:
            fp += 1
        elif a == positive and p != positive:
            fn += 1

    precision = tp / (tp + fp) if tp + fp > 0 else 0.0
    recall = tp / (tp + fn) if tp + fn > 0 else 0.0

    return precision, recall
