# Data analyst portfolio template

A one-page portfolio for your data analysis projects. It lists your name, a headline, a short About section and one card per project, and it reads well on a phone.

You need a free GitHub account and a laptop or desktop computer with a web browser. You don't install anything or type any commands.

The Rsquared Academy career guide (section 6, Publish your portfolio) walks through the same steps with more detail.

## 1. Copy this template to your account

1. Sign in to GitHub. The **Use this template** button shows only when you are signed in.
2. Above the file list, click **Use this template** → **Create a new repository**.
3. Under **Owner**, choose your own account.
4. In **Repository name**, type your username followed by `.github.io`, all in lower case. For the username `priya-sharma`, type `priya-sharma.github.io`.
5. Choose **Public**. If you see **Include all branches**, leave it unticked.
6. Click **Create repository** (on some screens, **Create repository from template**).

You should see a new repository named `your-username.github.io` under your account. It is your own copy; your changes never affect this template.

GitHub serves your page only from a repository named exactly like this. If you named it differently, click **Settings**, type the right name in **Repository name** and click **Rename**.

## 2. Turn the page on

GitHub Pages, GitHub's free website service, turns the files in a repository into a web page.

1. In your new repository, click **Settings**. If you don't see it, click **...** at the end of the row of tabs, then **Settings**.
2. In the left sidebar, under **Code, planning, and automation**, click **Pages**.
3. Under **Build and deployment**, under **Source**, choose **Deploy from a branch**.
4. In the branch menu, which starts at **None**, choose **main**. Leave the folder menu beside it at **/ (root)**, the top level of the repository.
5. Click **Save**.
6. Wait up to 10 minutes and reload the **Pages** settings. When your site's address and a **Visit site** button appear, click **Visit site**.

You should see this template's sample page at `https://your-username.github.io`.

A "404: There isn't a GitHub Pages site here" page in the first minutes is normal. Wait and reload. If it stays after 10 minutes, check that the repository's name is exactly `your-username.github.io` and that the repository is public.

## 3. Put your own content in

First keep a copy: click `index.html`, click the **Copy raw content** icon (two overlapping squares, top right of the file), paste it into Notepad or TextEdit and save it as `index-backup.txt`.

1. Click the pencil icon (**Edit file**).
2. Find each note that starts with `<!-- EDIT:`. The text to change sits just below it.
3. Most changes are words between tags, for example `<h1>Your Name</h1>` to `<h1>Priya Sharma</h1>`. Never delete a `<`, a `>` or a quotation mark.
4. Three kinds of text sit inside quotation marks within a tag. Change only the words between those quotation marks:
   - the page summary after `content=`
   - your contact links after `href=`; for email, keep `mailto:` and change the address both there and between the tags
   - each project card's button after `href=`: paste the project repository's address
5. For each project card, fill in the title, question, what you did and finding.
6. To add a project, copy a whole card, from `<li class="card">` to `</li>`, and paste it after the last card's `</li>` and before `</ul>`. Keep all six lines of each card. To remove a project, delete its whole card.
7. Click **Commit changes...**, then **Commit changes**.
8. Wait a minute or two, then reload your page. If the old page still shows, open it in a private browser window.

If the layout breaks after an edit, click the pencil icon, select all the text (Ctrl + A or Command + A), paste the text from `index-backup.txt` and commit.

## Project READMEs

Each project gets its own public repository with a README. `project-README-template.md` in this repository has a fill-in template: what the owner asked, how you answered it, a link to your code, what you found (with one chart) and a data line.

## Files

- `index.html`: your page; the only file you need to edit
- `style.css`: the look of the page; change `--accent` to change the accent colour
- `project-README-template.md`: the README template for your project repositories
- `sample-project/`: a finished example of a project README and its code; delete it from your copy when you like
- `.nojekyll`: tells GitHub Pages to publish the files as they are
- `LICENSE`: MIT licence; you may change and reuse this template freely

The footer has a small "Template by Rsquared Academy" link. Keep it or delete it, as you like.

The page loads no fonts, scripts or trackers from other sites.
