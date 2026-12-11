# Site institucional e blog

Projeto Django com site institucional responsivo, blog editorial, Tailwind CSS
compilado localmente e suporte PWA básico.

## Executar localmente

Instale as dependências do Tailwind e gere o CSS:

```powershell
npm install
npm run build:css
```

Durante o desenvolvimento, use `npm run watch:css` para recompilar os estilos
automaticamente.

Migre o banco, crie um usuário administrador e inicie o servidor:

```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

O painel fica em `/admin/`. Cadastre um artigo com título, slug, resumo e
conteúdo; marque **Publicado** para disponibilizá-lo. Se a data de publicação
ficar vazia, ela será preenchida ao salvar. Uma data futura agenda a publicação.

O PWA exige HTTPS fora de `localhost`. O service worker guarda a estrutura
principal e as páginas públicas visitadas; a página offline é exibida se uma
página ainda não estiver em cache.

Antes de publicar em produção, configure `DJANGO_SECRET_KEY`, `DEBUG` e `ALLOWED_HOSTS`
com valores apropriados ao ambiente e execute `python manage.py collectstatic`.

Configure a chave Django por variável de ambiente; não a coloque diretamente
em `projetc/settings.py`:

```powershell
$env:DJANGO_SECRET_KEY = "<gere uma chave longa e aleatoria>"
python manage.py runserver
```
