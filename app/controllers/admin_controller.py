from flask import Blueprint, render_template, session, redirect, request, url_for, flash
from app.models.user import User, db

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/admin/usuarios')
def lista_usuarios():
    # Controle de Acesso Baseado em Papéis (RBAC)
    if 'user_id' not in session:
        flash('Efetue o login primeiro.', 'warning')
        return redirect(url_for('auth.login'))

    if session.get('user_tipo') != 'admin':
        flash('Acesso negado! Recurso exclusivo para administradores.', 'danger')
        return redirect(url_for('user.index'))

    usuarios = User.query.all()
    return render_template('admin_lista.html', usuarios=usuarios)


@admin_bp.route('/editar-usuario/<int:id>', methods=['POST'])
def editar_usuario(id):
    usuario = User.query.get_or_404(id)
    
    nome = request.form.get('nome')
    email = request.form.get('email')
    tipo_usuario = request.form.get('tipo_usuario')

    usuario.nome = nome
    usuario.email = email

    if tipo_usuario:
        usuario.tipo_usuario = tipo_usuario

    db.session.commit()

    flash('Usuário atualizado com sucesso!', 'sucesso')

    return redirect(url_for('admin.lista_usuarios'))

@admin_bp.route('/apagar-usuario/<int:id>', methods=['POST'])
def apagar_usuario(id):
    usuario = User.query.get_or_404(id)
    db.session.delete(usuario)
    db.session.commit()
    return redirect(url_for('admin.lista_usuarios'))