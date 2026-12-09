from flask import request
from backend.database.database import get_connection, get_session, extend_session, get_user_by_id
from backend.database.budgets import migrate_budgets
import sqlite3


def visible(actor, budget):
    if actor['Type'] == 'admin':
        return True
    if budget['Department_ID'] is None and budget['Department']:
        return False  # unresolved legacy department
    if budget['Department_ID'] is not None and budget['Department_ID'] != actor['Department_ID']:
        return False
    return actor['Type'] == 'team_leader' or budget['Status'] == 'open'


def budget_admin(operation, params):
    methods = {'context': 'GET', 'list': 'GET', 'get': 'GET'}
    if operation not in methods:
        return {'message': 'Unknown budget operation'}, 404
    if request.method != methods[operation]:
        return {'message': 'Method not allowed'}, 405
    sid = params.get('session_id')
    session = get_session(sid) if sid else None
    actor = get_user_by_id(session['user_id']) if session else None
    if not actor or actor['User_Status'] != 'enabled':
        return {'message': 'Authentication required'}, 401
    if actor['Type'] not in ('admin', 'team_leader', 'standard'):
        return {'message': 'Access denied'}, 403
    extend_session(sid)
    conn = get_connection()
    try:
        migrate_budgets(conn)
        if operation == 'context':
            departments = conn.execute('SELECT ID, Name FROM Departments ORDER BY Name').fetchall()
            if actor['Type'] != 'admin':
                departments = [d for d in departments if d['ID'] == actor['Department_ID']]
            return {'role': actor['Type'], 'departments': [dict(d) for d in departments]}
        rows = conn.execute('''SELECT b.*, d.Name AS Department_Name FROM Budgets_table b
            LEFT JOIN Departments d ON d.ID = b.Department_ID ORDER BY b.Year DESC, b.Name, b.ID''').fetchall()
        budgets = [dict(b) for b in rows if visible(actor, b)]
        if operation == 'list':
            return {'budgets': budgets}
        if operation == 'get':
            budget = next((b for b in budgets if b['ID'] == int(params.get('budget_id', 0))), None)
            if not budget:
                return {'message': 'Budget not found'}, 404
            return {'budget': budget}
    except (ValueError, TypeError) as error:
        return {'message': str(error)}, 400
    except sqlite3.IntegrityError as error:
        return {'message': str(error)}, 409
    finally:
        conn.close()
