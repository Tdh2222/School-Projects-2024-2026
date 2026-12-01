import time

class StopWatch():
    def __init__(self, startTime=0, endTime=0):
        self.__startTime = startTime
        self.__endTime = endTime

    def start(self):
        self.__startTime = int(time.time() * 1000)/1000

    def stop(self):
        self.__endTime = time.time()

    def returnTime(self, thetime):
        totalSeconds = int(thetime)
        currentSecond = totalSeconds % 60
        totalMilliseconds = int(thetime * 1000)
        currentMilliseconds = totalMilliseconds % 100
        totalMinutes = totalSeconds // 60
        currentMinute = totalMinutes % 60
        totalHours = (totalMinutes // 60) - 5
        currentHour = totalHours % 24
        return f"{currentHour}:{currentMinute}:{currentSecond}:{currentMilliseconds}"


    def getStartTime(self):
        return self.returnTime(self.__startTime)

    def getEndTime(self):
        return self.returnTime(self.__endTime)

    def getElapsed(self):
        return self.returnTime(self.__endTime - self.__startTime)

    def __str__(self):
        return f"{self.startTime}:{self.endTime}\n{self.returnTime(self.__startTime)}:{self.returnTime(self.endTime)}"

        