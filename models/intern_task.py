from odoo import models,api,fields
from odoo.exceptions import UserError

class RakibsTask(models.Model):
    _name ='intern.task'
    _inherit = ['mail.thread','mail.activity.mixin']
    _description = 'A simple and easy module to track and manage intern tasks'
    _rec_name = 'task_name'

    task_name = fields.Char(string='Task Name', required=True, tracking=True)
    description = fields.Text(string='Description')
    assigned_user_id = fields.Many2one('res.users',string='Assigned User', tracking=True)

    start_date = fields.Date(string='Start Date', tracking=True)
    end_date = fields.Date(string='End Date', tracking=True) 


    state = fields.Selection([
        ('draft','Draft'),
        ('in_progress','In progress'),
        ('done','Done'),
     ], string = 'Status',default='draft',required=True, tracking=True)
    is_urgent = fields.Boolean(string='Is Urgent')
    duration = fields.Integer(string='Duration (Days)',compute='abc',store=True)

    @api.depends('start_date','end_date')
    def abc(self):
        for record in self:
            if record.start_date and record.end_date:
                delta = record.end_date - record.start_date
                record.duration =delta.days
            else:
                record.duration =0


    @api.onchange('is_urgent')
    def xyz(self):
        if self.is_urgent:
            return{
             'warning':{
                'title':"Urgent Task Warning",
                'message':"You have to mark this task as urgent.",
              }

            }


    def button_start(self):
        self.state ='in_progress'
    def button_finish(self):
        self.state ='done'




