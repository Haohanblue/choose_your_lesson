"""FastAPI application providing mock university course data."""

from typing import List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Choose Your Lesson",
    description="Mock service that exposes university course, enrollment, curriculum, and grade data.",
    version="0.1.0",
)


class Course(BaseModel):
    code: str = Field(..., description="课程代码")
    name: str = Field(..., description="课程名称")
    department: str = Field(..., description="开课院系")
    credits: float = Field(..., ge=0, description="学分")
    instructor: str = Field(..., description="任课老师")
    schedule: str = Field(..., description="上课时间安排")


class Enrollment(BaseModel):
    course_code: str = Field(..., description="课程代码")
    course_name: str = Field(..., description="课程名称")
    status: str = Field(..., description="选课状态，如已选/候补")
    classroom: str = Field(..., description="上课地点")


class CurriculumCourse(BaseModel):
    course_code: str = Field(..., description="课程代码")
    course_name: str = Field(..., description="课程名称")
    category: str = Field(..., description="类别，如通识课、专业核心课")
    credits: float = Field(..., ge=0, description="学分")


class CurriculumPlan(BaseModel):
    student_id: str
    student_name: str
    program: str = Field(..., description="培养方案所属专业")
    total_credits_required: float = Field(..., ge=0, description="毕业所需总学分")
    core_courses: List[CurriculumCourse]
    elective_courses: List[CurriculumCourse]


class EnrollmentResponse(BaseModel):
    student_id: str
    student_name: str
    enrollments: List[Enrollment]


class Grade(BaseModel):
    course_code: str
    course_name: str
    term: str = Field(..., description="学期")
    score: float = Field(..., ge=0, le=100, description="百分制成绩")
    grade_point: float = Field(..., ge=0, le=4.0, description="绩点")


class GradeReport(BaseModel):
    student_id: str
    student_name: str
    gpa: float = Field(..., ge=0, le=4.0, description="平均绩点")
    grades: List[Grade]


COURSES: List[Course] = [
    Course(
        code="CS101",
        name="程序设计基础",
        department="计算机学院",
        credits=3,
        instructor="王老师",
        schedule="周一 08:00-09:40 A3-201",
    ),
    Course(
        code="CS205",
        name="数据结构",
        department="计算机学院",
        credits=4,
        instructor="李老师",
        schedule="周二 13:30-15:10 A2-105",
    ),
    Course(
        code="MA120",
        name="高等数学（下）",
        department="数学学院",
        credits=5,
        instructor="张老师",
        schedule="周三 10:10-11:50 B1-301",
    ),
    Course(
        code="PH110",
        name="大学物理实验",
        department="物理学院",
        credits=1.5,
        instructor="赵老师",
        schedule="周四 14:00-16:40 实验楼C-210",
    ),
]


STUDENT_DATA = {
    "20230001": {
        "name": "张伟",
        "program": "计算机科学与技术",
        "enrollments": [
            Enrollment(
                course_code="CS101",
                course_name="程序设计基础",
                status="已选",
                classroom="A3-201",
            ),
            Enrollment(
                course_code="MA120",
                course_name="高等数学（下）",
                status="已选",
                classroom="B1-301",
            ),
            Enrollment(
                course_code="EN105",
                course_name="大学英语",
                status="候补",
                classroom="线上课程平台",
            ),
        ],
        "curriculum": CurriculumPlan(
            student_id="20230001",
            student_name="张伟",
            program="计算机科学与技术",
            total_credits_required=160,
            core_courses=[
                CurriculumCourse(
                    course_code="CS101",
                    course_name="程序设计基础",
                    category="专业核心课",
                    credits=3,
                ),
                CurriculumCourse(
                    course_code="CS205",
                    course_name="数据结构",
                    category="专业核心课",
                    credits=4,
                ),
            ],
            elective_courses=[
                CurriculumCourse(
                    course_code="AI210",
                    course_name="人工智能导论",
                    category="专业选修课",
                    credits=3,
                ),
                CurriculumCourse(
                    course_code="EC150",
                    course_name="宏观经济学",
                    category="通识选修课",
                    credits=2,
                ),
            ],
        ),
        "grades": GradeReport(
            student_id="20230001",
            student_name="张伟",
            gpa=3.6,
            grades=[
                Grade(
                    course_code="CS101",
                    course_name="程序设计基础",
                    term="2023-2024 秋季学期",
                    score=92,
                    grade_point=3.8,
                ),
                Grade(
                    course_code="MA110",
                    course_name="高等数学（上）",
                    term="2023-2024 秋季学期",
                    score=88,
                    grade_point=3.5,
                ),
                Grade(
                    course_code="PE101",
                    course_name="大学体育",
                    term="2023-2024 秋季学期",
                    score=95,
                    grade_point=4.0,
                ),
            ],
        ),
    },
    "20230002": {
        "name": "李静",
        "program": "信息管理与信息系统",
        "enrollments": [
            Enrollment(
                course_code="IM210",
                course_name="管理信息系统",
                status="已选",
                classroom="C1-406",
            ),
            Enrollment(
                course_code="ST130",
                course_name="概率论与数理统计",
                status="已选",
                classroom="B2-205",
            ),
        ],
        "curriculum": CurriculumPlan(
            student_id="20230002",
            student_name="李静",
            program="信息管理与信息系统",
            total_credits_required=150,
            core_courses=[
                CurriculumCourse(
                    course_code="IM210",
                    course_name="管理信息系统",
                    category="专业核心课",
                    credits=3,
                ),
                CurriculumCourse(
                    course_code="AC102",
                    course_name="会计学基础",
                    category="专业核心课",
                    credits=3,
                ),
            ],
            elective_courses=[
                CurriculumCourse(
                    course_code="MK220",
                    course_name="市场营销",
                    category="通识选修课",
                    credits=2,
                ),
            ],
        ),
        "grades": GradeReport(
            student_id="20230002",
            student_name="李静",
            gpa=3.2,
            grades=[
                Grade(
                    course_code="IM200",
                    course_name="管理学原理",
                    term="2023-2024 春季学期",
                    score=85,
                    grade_point=3.3,
                ),
                Grade(
                    course_code="EC120",
                    course_name="微观经济学",
                    term="2023-2024 春季学期",
                    score=78,
                    grade_point=2.8,
                ),
            ],
        ),
    },
}


@app.get("/courses", response_model=List[Course], summary="获取全校课程信息")
def list_courses() -> List[Course]:
    """返回学校当前开放的所有课程信息。"""

    return COURSES


def _get_student_record(student_id: str) -> dict:
    student = STUDENT_DATA.get(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail=f"未找到学号为 {student_id} 的学生信息")
    return student


@app.get(
    "/students/{student_id}/enrollments",
    response_model=EnrollmentResponse,
    summary="查询学生选课信息",
)
def get_student_enrollments(student_id: str) -> EnrollmentResponse:
    """返回指定学生当前的选课情况。"""

    student = _get_student_record(student_id)
    return EnrollmentResponse(
        student_id=student_id,
        student_name=student["name"],
        enrollments=student["enrollments"],
    )


@app.get(
    "/students/{student_id}/curriculum",
    response_model=CurriculumPlan,
    summary="查询学生培养方案",
)
def get_curriculum(student_id: str) -> CurriculumPlan:
    """返回指定学生的培养方案，包含核心课程与选修课程要求。"""

    student = _get_student_record(student_id)
    return student["curriculum"]


@app.get(
    "/students/{student_id}/grades",
    response_model=GradeReport,
    summary="查询学生成绩",
)
def get_grades(student_id: str) -> GradeReport:
    """返回指定学生的历次课程成绩及 GPA 信息。"""

    student = _get_student_record(student_id)
    return student["grades"]


__all__ = ["app"]
