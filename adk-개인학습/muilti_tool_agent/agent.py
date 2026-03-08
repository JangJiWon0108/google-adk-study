from google.adk.agents import Agent

def get_weather(city : str) -> dict:
    """
    특정 도시 이름을 입력받아, 해당 도시의 날씨를 반환한다.

    Args: 
        city(str): 도시의 이름이다.
    
    Returns:
        dict: 성공과 실패를 나타내는 상태(status)와 결과(result)이다.
    """
    if city == "서울":
        return {
            "status" : "success",
            "result" : "서울의 날씨는 맑음입니다."
        }
    else:
        return {
            "status" : "error",
            "result" : "에러입니다."
        }

def get_current_time(city : str) -> dict:
    """
    특정 도시 이름을 입력받아, 해당 도시의 현재 시간을 반환한다.

    Args: 
        city(str) : 도시의 이름이다.
    
    Returns:
        dict : 성공과 실패를 나타내는 상태(status)와 결과(result)이다.
    """
    if city == "서울":
        return {
            "status" : "success",
            "result" : "현재 서울은 21:00:00 입니다."
        }
    else:
        return {
            "status" : "error",
            "result" : "에러입니다."
        }


root_agent = Agent(
    name = "weather_time_agent",
    model = "gemini-2.0-flash-lite",
    description = "도시의 날씨와 시간 정보를 제공하는 에이전트",
    instruction = "사용자의 질문에 대해, 해당 도시의 날씨와 시간 정보를 답변합니다.",
    tools = [get_weather, get_current_time]
)