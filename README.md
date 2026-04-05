## Database design

The current database design is as follows:

```mermaid
classDiagram
direction BT

class club {
   varchar name
   text description
   datetime founded
   integer id
}
class club_leadership {
   integer club_id
   integer member_id
   integer role_id
   datetime began_role
   datetime ended_role
   integer id
}
class club_membership {
   datetime joined
   datetime left
   integer club_id
   integer member_id
   integer id
}
class club_role {
   varchar name
   text description
   integer id
}
class meeting {
   integer club_id
   integer id
}
class meeting_assignment {
   integer meeting_id
   integer member_id
   integer role_id
   integer id
}
class meeting_role {
   varchar name
   integer id
}
class member {
   integer id
}
class member_pathway {
   integer member_id
   integer pathway_id
   datetime pathway_started
   datetime pathway_completed
   integer id
}
class member_speech {
   integer member_id
   integer evaluator_id
   integer meeting_id
   integer speech_template_id
   varchar title
   float duration
   integer id
}
class pathway {
   varchar name
   text description
   datetime created
   datetime withdrawn
   integer id
}
class site_role {
   integer id
}
class speech_template {
   varchar title
   text description
   integer min_duration
   integer max_duration
   integer pathway_id
   integer id
}
class user {
   varchar username
   varchar email
   varchar name
   varchar type
   integer id
}
class web_user {
   integer id
}

club_leadership  -->  club : club_id
club_leadership  -->  club_role : role_id
club_leadership  -->  member : member_id
club_membership  -->  club : club_id
club_membership  -->  member : member_id
meeting  -->  club : club_id
meeting_assignment  -->  meeting : meeting_id
meeting_assignment  -->  meeting_role : role_id
meeting_assignment  -->  member : member_id
member  -->  user : id
member_pathway  -->  member : member_id
member_pathway  -->  pathway : pathway_id
member_speech  -->  meeting : meeting_id
member_speech  -->  member : evaluator_id
member_speech  -->  member : member_id
member_speech  -->  speech_template : speech_template_id
speech_template  -->  pathway : pathway_id
web_user  -->  user : id
```

It's designed for flexibility and extensibility.