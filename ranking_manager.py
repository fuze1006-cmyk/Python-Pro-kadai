import os

class RankingManager:
    """ランキングデータを管理するクラス"""#スコアを記録する仕組みの書き方がわからなかったため、Geminiにコードを考案してもらった。
    def __init__(self, filename="ranking.txt"):
        self.filename = filename

    def update_and_get_rank(self, new_score):
        # 1. 今までのスコアを読み込む
        scores = self._load_scores()
        
        # 2. 今回のスコアを追加
        scores.append(new_score)
        
        # 3. 高い順に並び替え
        scores.sort(reverse=True)
        
        # 4. 上位10件をファイルに上書き保存
        self._save_scores(scores[:10])
        
        # 5. 今回のスコアが何位か（1位〜）を返す
        return scores.index(new_score) + 1

    def _load_scores(self):
        """ファイルからスコアを読み込む"""
        if not os.path.exists(self.filename):
            return []
        
        scores = []
        with open(self.filename, "r") as f:
            for line in f:
                # 数字以外が混ざっていてもエラーにならないように
                try:
                    s = int(line.strip())
                    scores.append(s)
                except ValueError:
                    continue
        return scores

    def _save_scores(self, scores):
        """スコアをファイルに書き出す"""
        with open(self.filename, "w") as f:
            for s in scores:
                f.write(f"{s}\n")