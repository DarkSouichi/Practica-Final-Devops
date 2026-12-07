
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <title>Welinton Corporan | Proyecto Final</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            html {
                scroll-behavior: smooth;
            }

            body {
                font-family: -apple-system, BlinkMacSystemFont,
                    "Segoe UI", sans-serif;
                background: #f5f5f7;
                color: #1d1d1f;
                -webkit-font-smoothing: antialiased;
            }

            a {
                text-decoration: none;
                color: inherit;
            }

            /* NAVBAR */

            nav {
                height: 58px;
                padding: 0 8%;
                display: flex;
                justify-content: space-between;
                align-items: center;
                background: rgba(255, 255, 255, 0.75);
                backdrop-filter: blur(20px);
                position: sticky;
                top: 0;
                z-index: 10;
                border-bottom: 1px solid rgba(0,0,0,0.05);
            }

            .brand {
                font-size: 21px;
                font-weight: 700;
                letter-spacing: -1.5px;
            }

            .nav-label {
                font-size: 12px;
                color: #6e6e73;
            }

            /* HERO */

            .hero {
                max-width: 1050px;
                margin: auto;
                padding: 105px 25px 75px;
                text-align: center;
            }

            .eyebrow {
                color: #6e6e73;
                font-size: 13px;
                font-weight: 600;
                letter-spacing: 2px;
                margin-bottom: 28px;
            }

            h1 {
                font-size: clamp(42px, 7vw, 76px);
                font-weight: 700;
                letter-spacing: -4px;
                line-height: 1.08;
                max-width: 850px;
                margin: auto;
            }

            .hero-subtitle {
                color: #6e6e73;
                font-size: clamp(19px, 3vw, 26px);
                margin-top: 22px;
                letter-spacing: -0.7px;
            }

            /* VISUAL */

            .visual {
                max-width: 850px;
                height: 320px;
                margin: 65px auto 0;
                border-radius: 28px;
                background:
                    radial-gradient(
                        ellipse at 50% 45%,
                        #ffffff 0%,
                        #e6e8ed 45%,
                        #d5d8df 100%
                    );
                display: flex;
                align-items: center;
                justify-content: center;
                overflow: hidden;
                position: relative;
            }

            .orb {
                width: 180px;
                height: 180px;
                border-radius: 50%;
                background:
                    radial-gradient(
                        circle at 32% 25%,
                        #ffffff 0%,
                        #f6f7fa 15%,
                        #cbd0da 48%,
                        #858d9b 75%,
                        #e8eaf0 100%
                    );
                box-shadow:
                    inset -15px -20px 35px rgba(70,80,100,0.15),
                    0 35px 65px rgba(40,50,70,0.22);
                animation: float 6s ease-in-out infinite;
            }

            @keyframes float {
                0%, 100% {
                    transform: translateY(0);
                }
                50% {
                    transform: translateY(-15px);
                }
            }

            /* MESSAGE */

            .message {
                text-align: center;
                padding: 65px 25px 85px;
                background: white;
            }

            .message h2 {
                font-size: clamp(36px, 6vw, 55px);
                letter-spacing: -2.5px;
                margin-bottom: 18px;
            }

            .message p {
                max-width: 570px;
                margin: auto;
                color: #6e6e73;
                font-size: 17px;
                line-height: 1.8;
            }

            /* ABOUT */

            .about {
                max-width: 900px;
                margin: auto;
                padding: 100px 25px;
            }

            .section-label {
                color: #86868b;
                font-size: 12px;
                letter-spacing: 2px;
                font-weight: 600;
                margin-bottom: 18px;
            }

            .about h2 {
                font-size: clamp(32px, 5vw, 48px);
                letter-spacing: -2px;
                margin-bottom: 35px;
            }

            .author-card {
                background: white;
                padding: 35px;
                border-radius: 24px;
                box-shadow: 0 4px 25px rgba(0,0,0,0.025);
            }

            .author-label {
                font-size: 12px;
                color: #86868b;
                letter-spacing: 1.5px;
                margin-bottom: 12px;
            }

            .author-name {
                font-size: 30px;
                font-weight: 650;
                letter-spacing: -1px;
            }

            .author-career {
                color: #6e6e73;
                margin-top: 9px;
                font-size: 15px;
            }

            /* TECHNOLOGIES */

            .technologies {
                max-width: 900px;
                margin: auto;
                padding: 0 25px 100px;
            }

            .tech-grid {
                display: grid;
                grid-template-columns: repeat(4, 1fr);
                gap: 15px;
            }

            .tech {
                background: white;
                padding: 25px 15px;
                border-radius: 18px;
                text-align: center;
                transition: transform 0.25s ease;
            }

            .tech:hover {
                transform: translateY(-5px);
            }

            .tech h3 {
                font-size: 16px;
                margin-bottom: 8px;
            }

            .tech p {
                color: #86868b;
                font-size: 12px;
            }

            /* FOOTER */

            footer {
                background: #e8e8ed;
                padding: 30px 20px;
                text-align: center;
                color: #86868b;
                font-size: 12px;
                line-height: 2;
            }

            @media (max-width: 650px) {
                nav {
                    padding: 0 22px;
                }

                .hero {
                    padding-top: 75px;
                }

                h1 {
                    letter-spacing: -2px;
                }

                .visual {
                    height: 240px;
                    margin-top: 45px;
                }

                .orb {
                    width: 140px;
                    height: 140px;
                }

                .tech-grid {
                    grid-template-columns: repeat(2, 1fr);
                }

                .author-card {
                    padding: 25px;
                }

                .author-name {
                    font-size: 25px;
                }
            }

            @media (prefers-reduced-motion: reduce) {
                *, *::before, *::after {
                    animation: none !important;
                    transition: none !important;
                    scroll-behavior: auto !important;
                }
            }
        </style>
    </head>

    <body>

        <nav>
            <a href="#" class="brand">WC.</a>
            <span class="nav-label">PROYECTO FINAL · ELECTIVA II</span>
        </nav>

        <main>

            <section class="hero">
                <p class="eyebrow">Electiva 2 (DevOps) · 2026</p>

                <h1>
                    La tecnología empieza con una idea.
                </h1>

                <p class="hero-subtitle">
                    Y esta empieza con un Hola Mundo.
                </p>

                <div class="visual">
                    <div class="orb"></div>
                </div>
            </section>

            <section class="message">
                <h2>¡Hola Mundo!</h2>

                <p>
                    Esta pequeña aplicación representa mi proyecto
                    final de Electiva II. Un ejercicio práctico para
                    aplicar conocimientos de desarrollo web,
                    contenedores, automatización e integración
                    y despliegue continuo.
                </p>
            </section>

            <section class="about">
                <p class="section-label">EL DESARROLLADOR</p>

                <h2>Un proyecto, una oportunidad para aprender.</h2>

                <div class="author-card">
                    <p class="author-label">DESARROLLADO POR</p>

                    <p class="author-name">
                        Welinton Corporan
                    </p>

                    <p class="author-career">
                        Estudiante de Desarrollo de Software
                    </p>
                </div>
            </section>

            <section class="technologies">
                <p class="section-label">TECNOLOGÍAS USADAS</p>

                <h2 style="font-size: 32px; letter-spacing: -1.5px;
                    margin-bottom: 30px;">
                    Hecho con estas herramientas.
                </h2>

                <div class="tech-grid">

                    <div class="tech">
                        <h3>Python</h3>
                        <p>Lenguaje</p>
                    </div>

                    <div class="tech">
                        <h3>Flask</h3>
                        <p>Framework web</p>
                    </div>

                    <div class="tech">
                        <h3>Docker</h3>
                        <p>Contenedores</p>
                    </div>

                    <div class="tech">
                        <h3>GitHub Actions</h3>
                        <p>Automatización CI/CD</p>
                    </div>

                </div>
            </section>

        </main>

        <footer>
            Proyecto Final de Electiva II<br>
            Desarrollado por Welinton Corporan · 2026
        </footer>

    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
