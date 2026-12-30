from rest_framework import serializers

class BrawlStatsSerializer(serializers.Serializer):
    player_info = serializers.SerializerMethodField()
    trophies = serializers.SerializerMethodField()
    club = serializers.SerializerMethodField()
    exp = serializers.SerializerMethodField()
    victories = serializers.SerializerMethodField()
    avg = serializers.SerializerMethodField()
    brawlers = serializers.SerializerMethodField()
    hyperCharges = serializers.SerializerMethodField()
    starPowers = serializers.SerializerMethodField()
    gadgets = serializers.SerializerMethodField()
    gears = serializers.SerializerMethodField()
    level_11 =  serializers.SerializerMethodField()
    level_10 =  serializers.SerializerMethodField()
    level_9 =  serializers.SerializerMethodField()
    level_8 =  serializers.SerializerMethodField()
    level_7 =  serializers.SerializerMethodField()
    level_6 =  serializers.SerializerMethodField()
    level_5 =  serializers.SerializerMethodField()
    level_4 =  serializers.SerializerMethodField()
    level_3 =  serializers.SerializerMethodField()
    level_2 =  serializers.SerializerMethodField()
    level_1 =  serializers.SerializerMethodField()
    full_pumping_level_gold = serializers.SerializerMethodField()
    full_pumping_level_power_points = serializers.SerializerMethodField()
    full_starPowers_prise = serializers.SerializerMethodField()
    full_gadgets_prise = serializers.SerializerMethodField()
    full_gears_prise = serializers.SerializerMethodField()
    full_full = serializers.SerializerMethodField()
    staffing = serializers.SerializerMethodField()
    time = serializers.SerializerMethodField()
    max_win_streak =serializers.SerializerMethodField()
    champion = serializers.SerializerMethodField()





    def get_player_info(self, data):
        icon_id = data.get("icon", {}).get("id", 28000000)
        return {
            "tag": data.get("tag"),
            "name": data.get("name"),
            "name_solor": data.get("nameColor"),
            "icon": f"https://cdn.brawlify.com/profile-icons/regular/{icon_id}.png"
        }
    
    def get_trophies(self, data):
        return {
            "current": data.get("trophies"),
            "highest": data.get("highestTrophies"),
        }
    
    def get_exp(self, data):
        return {
            "level": data.get("expLevel", 0),
            "points": data.get("expPoints", 0)
        }
    
    def get_victories(self, data):
        return {
            "trio": data.get("3vs3Victories", 0),
            "duo": data.get("duoVictories", 0),
            "solo": data.get("soloVictories", 0)
        }

    def get_brawlers(self, data):
        brawler_list = data.get("brawlers", [])
        return len(brawler_list)
    
    def get_hyperCharges(self, data):
        total = 0
        for brawler in data.get("brawlers", []):
            hyperCharges = brawler.get("hyperCharges", [])
            total += len(hyperCharges)
        return (total)

    def get_starPowers(self, data):
        total = 0
        for brawler in data.get("brawlers", []):
            star = brawler.get("starPowers", [])
            total += len(star)
        return (total)
    
    def get_gadgets(self, data):
        total = 0
        for brawler in data.get("brawlers", []):
            gadget = brawler.get("gadgets", [])
            total += len(gadget)
        return (total)
    
    def get_gears(self, data):
        total = 0
        for brawler in data.get("brawlers", []):
            gear = brawler.get("gears", [])
            total += len(gear)
        return (total)
    
    def get_club(self, data):
        icon_id = data.get("club_info", {}).get("badgeId", 8000000)
        return {
            "name": data.get("club_info", {}).get("name"),
            "tag": data.get("club_info", {}).get("tag"),
            "icon": f"https://cdn.brawlify.com/club-badges/regular/{icon_id}.png",
            "trophies": data.get("club_info", {}).get("trophies", 0),
        }

    def get_level_11(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 11:
                item += 1
        return (item)
    
    def get_level_10(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 10:
                item += 1
        return (item)
    
    def get_level_9(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 9:
                item += 1
        return (item)
    
    def get_level_8(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 8:
                item += 1
        return (item)
    
    def get_level_7(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 7:
                item += 1
        return (item)
    
    def get_level_6(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 6:
                item += 1
        return (item)
    
    def get_level_5(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 5:
                item += 1
        return (item)
    
    def get_level_4(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 4:
                item += 1
        return (item)
    
    def get_level_3(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 3:
                item += 1
        return (item)
    
    def get_level_2(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 2:
                item += 1
        return (item)
    
    def get_level_1(self, data):
        item = 0
        for brawler in data.get("brawlers", []):
            level = brawler.get("power", 1)
            if level == 1:
                item += 1
        return (item)
    
    def get_full_pumping_level_gold(self, data):
        total = (self.get_level_10(data) * 2800 + self.get_level_9(data) * 4675 + self.get_level_8(data) * 6925 + self.get_level_7(data) * 7225 + self.get_level_6(data) * 7475 + self.get_level_5(data) * 7525 + self.get_level_4(data) * 7635 + self.get_level_3(data) * 7710 + self.get_level_2(data) * 7745 + self.get_level_1(data) * 7765)
        return (total)
    
    def get_full_pumping_level_power_points(self, data):
        total = (self.get_level_10(data) * 1440 + self.get_level_9(data) * 2330 + self.get_level_8(data) * 2880 + self.get_level_7(data) * 3220 + self.get_level_6(data) * 3430 + self.get_level_5(data) * 3560 + self.get_level_4(data) * 3640 + self.get_level_3(data) * 3690 + self.get_level_2(data) * 3720 + self.get_level_1(data) * 3740)
        return(total)
    
    def get_full_starPowers_prise(self, data):
        count_brawlers = self.get_brawlers(data)
        current_star_powers = self.get_starPowers(data)
        total_star_needed = (count_brawlers * 2) - current_star_powers
        total_price = max(0,total_star_needed) * 2000
        return total_price
    
    def get_full_gadgets_prise(self, data):
        count_brawlers = self.get_brawlers(data)
        current_gadgets = self.get_gadgets(data)
        total_gadgets_needed = (count_brawlers * 2) - current_gadgets
        total_price = max(0, total_gadgets_needed) * 1000
        return total_price
    
    def get_full_gears_prise(self, data):
        count_brawlers = self.get_brawlers(data)
        current_gears = self.get_gears(data)
        total_gears_needed = (count_brawlers * 2) - current_gears
        total_price = max(0, total_gears_needed) * 1000
        return total_price
    
    def get_full_full(self, data):
        full_starPowers_prise = self.get_full_starPowers_prise(data)
        full_gadgets_prise = self.get_full_gadgets_prise(data)
        full_gears_prise = self.get_full_gears_prise(data)
        full_pumping_level_gold = self.get_full_pumping_level_gold(data)
        total = (full_starPowers_prise + full_gadgets_prise + full_gears_prise + full_pumping_level_gold)
        return total

    def get_avg(self, data):
        brawlers = data.get("brawlers", [])
        if not brawlers:
            return 0

        total_rank = 0
        total_power_level = 0
        total_win_streak = 0
        count = len(brawlers)

        # Рахуємо все за один цикл (це швидше)
        for brawler in brawlers:
            total_rank += brawler.get("rank", 0)
            total_power_level += brawler.get("power", 0)
            total_win_streak += brawler.get("maxWinStreak", 0)

        trophies = data.get("trophies", 0)
        avg_rank = total_rank / count
        final_rank = min(round(avg_rank, 1), 51)
        id_img = int(round(min(avg_rank, 51), 0))

        return {
            "rank": final_rank,
            "rank_img": f"https://cdn.brawlify.com/tiers/regular/{id_img}.png",
            "power_level": round(total_power_level / count, 1),
            "trophies": round(trophies / count, 1),
            "win_streak": round(total_win_streak / count, 1),
        }
    
    

    def get_staffing(self, data):
        staff = 0
        brawlers = data.get("brawlers", [])
        staff_global = 0
        staffing_current_full = (len(brawlers) * 7)
        staffing_global_full = (100 * 7)
        for brawler in brawlers:
            if brawler.get("starPowers", []):
                staff += 1
            if brawler.get("gadgets", []):
                staff += 0.5
            if len(brawler.get("gears", [])) == 1:
                staff += 0.25
            if len(brawler.get("gears", [])) >= 2:
                staff += 0.5

        staff += (self.get_level_11(data) * 5 + self.get_level_10(data) * 3.9 + self.get_level_9(data) * 3 + self.get_level_8(data) * 2.2 + self.get_level_7(data) * 1.6 + self.get_level_6(data) * 1.1 + self.get_level_5(data) * 0.7 + ((self.get_level_4(data) + self.get_level_3(data) + self.get_level_2(data) + self.get_level_1(data))) * 0.4)
        return {
            "staffing_current": round((staff / staffing_current_full) * 100),
            "staffing_global": round((staff / staffing_global_full) * 100)
        }

    def get_time(self, data):
        highestTrophiesss = data.get("highestTrophies", 0)
        Victoriesss3vs3 = data.get("3vs3Victories", 0)
        soloVictoriesss = data.get("soloVictories", 0)
        duoVictoriesss = data.get("duoVictories", 0)
        starrr = self.get_starPowers(data)
        gadgetsss = self.get_gadgets(data)
        gearsss = self.get_gears(data)
        timeee = ((Victoriesss3vs3 * 2.33) + (soloVictoriesss * 2.5) + (duoVictoriesss * 2.5)) / 60
        if timeee == 0:
            timeee = 0
        else:
            timeee = timeee + ((timeee / 100) * 48)
        # if 0 < highestTrophiesss < 10000:
        #     timeee += 43.5
        # elif 10001 < highestTrophiesss < 20000:
        #     timeee += 51.5
        # elif 20001 < highestTrophiesss < 30000:
        #     timeee += 58.7
        # elif 30001 < highestTrophiesss < 40000:
        #     timeee += 66
        # elif 40001 < highestTrophiesss < 50000:
        #     timeee += 73
        # elif 50001 < highestTrophiesss < 60000:
        #     timeee += 80
        # elif 60001 < highestTrophiesss < 70000:
        #     timeee += 87
        # elif 70001 < highestTrophiesss < 80000:
        #     timeee += 93
        # elif 80001 < highestTrophiesss < 90000:
        #     timeee += 101
        # elif 90001 < highestTrophiesss < 100000:
        #     timeee += 107
        # else:
        #     timeee += 135

        timeee += (starrr * 0.5 + gadgetsss * 0.25 + gearsss * 0.1)
        return round(timeee, 1)
    

    def get_max_win_streak(self, data):
        brawlers = data.get("brawlers", [])
        max_streak = max((brawler.get("maxWinStreak", 0) for brawler in brawlers), default=0)
        return max_streak
    
    def get_champion(self, data):
        champion = data.get("isQualifiedFromChampionshipChallenge", False)
        if champion:
            championship = "passed"
        else:
            championship = "failed"
        return championship
    