from typing import Dict, List, Optional

from pydantic import BaseModel, Field

# 발사 조건과 행성 크기·질량 배율을 담는 궤적 예측 요청 모델
class PredictRequest(BaseModel):
    angle: float
    vertical_angle: float
    speed: float
    start_time: float
    mode: str
    date: str
    mass_scales: Dict[str, float] = Field(default_factory=dict)
    radius_scales: Dict[str, float] = Field(default_factory=dict)

# 계산된 궤적, 속도, 충돌 및 최근접 접근 정보를 담는 응답 모델
class PredictResponse(BaseModel):
    positions: List[List[float]]
    speeds: List[float]
    times: List[float]
    collision: Optional[str]
    initial_speed: float
    closest_name: str
    closest_distance: float
    closest_influence_radius: float
    inside_influence_name: Optional[str]