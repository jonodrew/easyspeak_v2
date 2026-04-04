from datetime import datetime

from flask_login import UserMixin
from sqlalchemy import ForeignKey, Text, and_
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import Mapped, mapped_column, relationship

from extensions import db


class User(UserMixin, db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True)
    email: Mapped[str]
    name: Mapped[str]
    type: Mapped[str]

    __mapper_args__ = {"polymorphic_identity": "user", "polymorphic_on": "type"}


class Member(User):
    id: Mapped[int] = mapped_column(ForeignKey("user.id"), primary_key=True)
    club_roles: Mapped[list[ClubRole]] = relationship(
        "ClubRole", back_populates="member"
    )

    __mapper_args__ = {
        "polymorphic_identity": "member",
    }


class WebUser(User):
    id: Mapped[int] = mapped_column(ForeignKey("user.id"), primary_key=True)
    site_roles: Mapped[list[SiteRole]] = relationship(
        "SiteRole", back_populates="web_user"
    )

    __mapper_args__ = {
        "polymorphic_identity": "web_user",
    }


class SiteRole(db.Model):
    id = db.Column(db.Integer, primary_key=True)


class ClubRole(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name: Mapped[str]
    description: Mapped[str] = mapped_column(Text)


class Club(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name: Mapped[str]
    description: Mapped[str] = mapped_column(Text)
    founded: Mapped[datetime]

    leadership_team: Mapped[list[ClubLeadership]] = relationship()

    # hybrid property: allows query filtering at the database level
    @hybrid_property
    def current_leadership_team(self):
        return [
            assignment
            for assignment in self.leadership_assignments
            if assignment.end_date is None and assignment.start_date <= datetime.now()
        ]

    @current_leadership_team.expression
    def current_leadership_team(cls):  # noqa: N805
        from sqlalchemy import select

        # returns a correlated subquery (SQL-level)
        return (
            select(ClubLeadership)
            .where(
                and_(
                    ClubLeadership.club_id == cls.id, ClubLeadership.end_date.is_(None)
                )
            )
            .correlate(cls)
        )


class ClubLeadership(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    club_id: Mapped[int] = mapped_column(ForeignKey("club.id"))
    member_id: Mapped[int] = mapped_column(ForeignKey("member.id", name="fk_member_id"))
    role_id: Mapped[int] = mapped_column(ForeignKey("club_role.id"))

    began_role: Mapped[datetime]
    ended_role: Mapped[datetime] = mapped_column(nullable=True)


class ClubMembership(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    joined: Mapped[datetime]
    left: Mapped[datetime]

    club_id: Mapped[int] = mapped_column(ForeignKey("club.id"))
    member_id: Mapped[int] = mapped_column(ForeignKey("member.id", name="fk_member_id"))


class Meeting(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    club_id = mapped_column(ForeignKey("club.id", name="fk_club_id"))
    club = relationship("Club", back_populates="meetings")


class MeetingRole(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name: Mapped[str]


class MeetingAssignment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    meeting = relationship("Meeting")
    meeting_id = mapped_column(ForeignKey("meeting.id"))

    member = relationship("Member")
    member_id = mapped_column(ForeignKey("member.id"))

    role = relationship("MeetingRole")
    role_id = mapped_column(ForeignKey("meeting_role.id"))


class SpeechTemplate(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title: Mapped[str]
    description: Mapped[str] = mapped_column(Text)
    min_duration: Mapped[int] = mapped_column(default=5)
    max_duration: Mapped[int] = mapped_column(default=7)

    pathway_id = mapped_column(ForeignKey("pathway.id", name="fk_pathway_id"))
    pathway = relationship("Pathway", back_populates="speeches")


class MemberSpeech(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title: Mapped[str]
    duration: Mapped[float]

    member_id = mapped_column(ForeignKey("member.id", name="fk_member_id"))
    member = relationship("Member", back_populates="speeches")

    evaluator_id = mapped_column(ForeignKey("member.id", name="fk_evaluator_id"))
    evaluator = relationship("Member", back_populates="evaluated_speeches")

    meeting_id = mapped_column(ForeignKey("meeting.id", name="fk_meeting_id"))
    meeting = relationship("Meeting", back_populates="meeting_speeches")

    speech_template_id = mapped_column(
        ForeignKey("speech_template.id", name="fk_speech_template_id")
    )
    speech_template: Mapped[SpeechTemplate] = relationship()


class Pathway(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name: Mapped[str]
    description: Mapped[str] = mapped_column(Text)

    created: Mapped[datetime] = mapped_column(default=datetime.now)
    withdrawn: Mapped[datetime] = mapped_column(nullable=True)


class MemberPathway(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    member_id = mapped_column(ForeignKey("member.id", name="fk_member_id"))
    pathway_id = mapped_column(ForeignKey("pathway.id", name="fk_pathway_id"))

    pathway_started: Mapped[datetime]
    pathway_completed: Mapped[datetime] = mapped_column(nullable=True)
