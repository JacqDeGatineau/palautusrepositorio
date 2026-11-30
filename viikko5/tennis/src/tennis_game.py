class TennisGame:
    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2
        self.player1_points = 0
        self.player2_points = 0
        self.points_to_win = 4

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_points = self.player1_points + 1
        else:
            self.player2_points = self.player2_points + 1

    def points_to_score(self, points):
        scores = ["Love", "Fifteen", "Thirty", "Forty"]
        return scores[points]

    def points_even(self, points):
        if points >= 3:
            return "Deuce"
        score = self.points_to_score(points)
        result = f"{score}-All"
        return result

    def score(self, player1_points, player2_points):
        player1_score = self.points_to_score(player1_points)
        player2_score = self.points_to_score(player2_points)
        return f"{player1_score}-{player2_score}"

    def game(self, player1_points, player2_points):
        difference = player1_points - player2_points

        match difference:
            case -1:
                return "Advantage player2"
            case 0:
                return "Deuce"
            case 1:
                return "Advantage player1"
            case _ if difference >= 2:
                return "Win for player1"
            case _ if difference <= -2:
                return "Win for player2"

    def get_score(self):
        if self.player1_points >= self.points_to_win or self.player2_points >= self.points_to_win:
            return self.game(self.player1_points, self.player2_points)
        elif self.player1_points == self.player2_points:
            return self.points_even(self.player1_points)
        else:
            return self.score(self.player1_points, self.player2_points)
