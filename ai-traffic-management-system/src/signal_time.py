def signal_time(lane_1,lane_2,lane_3):

    total_vehicle = lane_1 + lane_2 + lane_3

    if total_vehicle == 0:
        return {
            "lane_1": 60,
            "lane_2": 60,
            "lane_3": 60
        }
    
    total_cycle = 180

    green_1 = int((lane_1/total_vehicle)*total_cycle)
    green_2 = int((lane_2/total_vehicle)*total_cycle)
    green_3 = int((lane_3/total_vehicle)*total_cycle)

    green_1 = max(20, green_1)
    green_2 = max(20, green_2)
    green_3 = max(20, green_3)

    return {
        "lane_1": green_1,
        "lane_2": green_2,
        "lane_3": green_3
    }