# -*- coding: utf-8 -*-
from flask_wtf import FlaskForm
from wtforms import HiddenField, IntegerField, StringField, SubmitField
from wtforms.validators import DataRequired

class ClientForm(FlaskForm):
    id = HiddenField('ID')
    name = StringField('Name', validators=[DataRequired()])
    lastname = StringField('Last Name', validators=[DataRequired()])
    membership = IntegerField('Membership', validators=[DataRequired()])
    save = SubmitField('Save')