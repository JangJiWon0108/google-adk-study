from sqlalchemy import create_engine
from sqlalchemy import text
from sqlalchemy.orm import sessionmaker

# 접속 정보
DB_USER = "postgres"
DB_PASSWORD = "0108"
DB_HOST = "localhost" 
DB_PORT = "5432"
DB_NAME = "google_adk_study"

# Connection URI 생성
# postgresql+psycopg2 드라이버 사용
DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Engine 생성
engine = create_engine(
    DATABASE_URL,
    echo=False,             # 운영 환경에서는 False, 디버깅 시 True
    pool_size=5,            # 기본 커넥션 풀 크기 (2보다는 조금 넉넉히 5 정도 추천)
    max_overflow=10,        # 풀이 꽉 찼을 때 추가로 허용할 커넥션 수
    pool_recycle=3600,      # 1시간마다 커넥션 재생성 (MySQL 연결 끊김 방지)
    pool_timeout=30,        # 커넥션 획득 대기 시간 (3초는 너무 짧을 수 있어 30초 권장)
    isolation_level="READ COMMITTED" # Dirty Read 방지를 위해 보통 READ COMMITTED 사용
)
print("Engine 생성 성공 : {}".format(engine))

# 세션 생성
Session = sessionmaker(bind=engine)
print("Session 생성 성공 : {}".format(Session))

# INSERT
with Session() as session:
    insert_text = text("INSERT INTO test (id, name) VALUES (:id, :name)")
    insert_param = {"id": 1, "name": "지원"}
    session.execute(insert_text, insert_param)
    session.commit()

# SELECT
with Session() as session:
    select_text = text("SELECT id, name FROM test")
    result = session.execute(select_text)
    for row in result:
        print(row)

# UPDATE
with Session() as session:
    update_text = text("UPDATE test SET name = :name WHERE id = :id")
    update_param = {"id": 1, "name": "수빈"}
    session.execute(update_text, update_param)
    session.commit()

# DELETE
with Session() as session:
    delete_text = text("DELETE FROM test WHERE id = :id")
    delete_param = {"id": 1}
    session.execute(delete_text, delete_param)
    session.commit()





