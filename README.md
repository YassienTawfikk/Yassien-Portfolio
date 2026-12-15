<p align="center">
  <img src="https://res.cloudinary.com/dzn4mqtzg/image/upload/v1766512255/Yassien_Portfolio_Poster_c8nips.webp" alt="Yassien Portfolio Poster">
</p>

### [Portfolio Hyperlink](https://ytawfik-portfolio.vercel.app/)

## Project Overview

This is the **V2** iteration of my personal portfolio. It is a high-performance, static web application designed to showcase my projects, skills, and credentials. Unlike the previous version, this build utilizes a custom **Python-based static site generator** to produce lightweight, SEO-friendly HTML/CSS/JS.

## Features

- **Performance**: Static HTML generation ensures lightning-fast load times.
- **Custom Build System**: A Python script (`scripts/build.py`) orchestrates content injection using Jinja2 templates.
- **Responsive Design**: Built with Bootstrap 5 and custom CSS for a seamless experience on all devices.
- **Dynamic Content**: JSON-based data management for easy updates to projects and skills.

## Tech Stack

- **Build Logic**: Python 3, Jinja2
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Styling**: Bootstrap 5, FontAwesome
- **Deployment**: Vercel (Static)

## Portfolio MCP server

The site build writes `public/portfolio-data.json` from the same content used by
the website. The separate MCP server bundles this export for stdio and Streamable
HTTP clients. Run `python3 scripts/sync_mcp.py` after building the site to refresh
the export and public documents in the server’s checkout. [MCP server repository](https://huggingface.co/spaces/yassientawfikk/portfolio-mcp-server)

---

### Author

<div>
  <table align="center">
    <tr>
      <td align="center">
        <a href="https://github.com/YassienTawfikk" target="_blank">
          <img src="https://avatars.githubusercontent.com/u/126521373?v=4" width="120px;" alt="Yassien Tawfik"/><br/>
          <sub><b>Yassien Tawfik</b></sub>
        </a>
      </td>
    </tr>
  </table>
</div>
