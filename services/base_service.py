from sqlalchemy.exc import IntegrityError, InvalidRequestError

from extensions import db


class BaseService:
    model = None  # subclass should set this

    @classmethod
    def get(cls, obj_id):
        return cls.model.query.get(obj_id)

    @classmethod
    def create(cls, **kwargs):
        """
        Create a new object with provided keyword arguments, saving it to the database.

        :param kwargs: Keyword arguments representing attribute-value pairs for the new object
        :return: The newly created object
        """
        obj = cls.model(**kwargs)
        db.session.add(obj)
        db.session.commit()
        return obj

    @classmethod
    def update(cls, obj, **kwargs):
        """
        Update an existing object with provided keyword arguments, saving it to the database.

        :param obj: The object to update
        :param kwargs: Keyword arguments representing attribute-value pairs to update
        :return: The updated object
        """
        for key, value in kwargs.items():
            if hasattr(obj, key):
                setattr(obj, key, value)
        db.session.commit()
        return obj

    @classmethod
    def delete(cls, obj):
        """
        Delete an existing object from the database.

        :param obj: The object to delete
        :return: True if deletion was successful, False otherwise
        """
        try:
            db.session.delete(obj)
            db.session.commit()
            return True
        except (IntegrityError, InvalidRequestError) as e:
            db.session.rollback()
            # Optionally log the error
            print(f"Failed to delete {obj}: {e}")
            return False
