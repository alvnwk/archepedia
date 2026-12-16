<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:atom="http://www.w3.org/2005/Atom">
<xsl:output method="html" encoding="UTF-8" indent="yes"/>
<xsl:template match="/rss/channel">
<xsl:variable name="fr" select="language = 'fr'"/>
<html>
<xsl:attribute name="lang"><xsl:value-of select="language"/></xsl:attribute>
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="robots" content="noindex"/>
<title><xsl:value-of select="title"/></title>
<style>
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Helvetica,Arial,sans-serif;background:#f7f6f2;color:#0e0e0e;line-height:1.55}
.top{background:#101e35;color:#f3efe6;padding:40px 6vw 32px}.top h1{margin:0 0 10px;font-size:32px;letter-spacing:-.03em}.top p{margin:0 0 8px;color:#c9cfda;max-width:720px}
.addr{display:inline-block;margin-top:10px;padding:8px 14px;border-radius:10px;background:rgba(255,255,255,.1);font-family:ui-monospace,Menlo,monospace;font-size:14px;color:#fff;word-break:break-all}
.top a{color:#c9a96e}main{padding:24px 6vw 60px;max-width:900px}
.it{border-bottom:1px solid #e4e2dc;padding:16px 0}.it time{font-size:13px;color:#6b7383}.it a{display:block;font-weight:600;color:#0e0e0e;font-size:17px;margin:2px 0 4px;text-decoration:none}.it a:hover{text-decoration:underline}.it p{margin:0;color:#4b5462;font-size:15px}
</style>
</head>
<body>
<div class="top">
<h1><xsl:value-of select="title"/></h1>
<p><xsl:choose><xsl:when test="$fr">Ceci est un flux RSS. Pour suivre les actualités d’Archè, copiez l’adresse ci-dessous dans votre lecteur de flux (Feedly, Inoreader, NetNewsWire, Thunderbird…).</xsl:when><xsl:otherwise>This is an RSS feed. To follow Archè news, copy the address below into your feed reader (Feedly, Inoreader, NetNewsWire, Thunderbird…).</xsl:otherwise></xsl:choose></p>
<span class="addr"><xsl:value-of select="atom:link/@href"/></span>
<p style="margin-top:14px"><a><xsl:attribute name="href"><xsl:value-of select="link"/></xsl:attribute><xsl:choose><xsl:when test="$fr">Retour au site</xsl:when><xsl:otherwise>Back to the site</xsl:otherwise></xsl:choose></a></p>
</div>
<main>
<xsl:for-each select="item">
<div class="it"><time><xsl:value-of select="substring(pubDate,6,11)"/></time>
<a><xsl:attribute name="href"><xsl:value-of select="link"/></xsl:attribute><xsl:value-of select="title"/></a>
<p><xsl:value-of select="description"/></p></div>
</xsl:for-each>
</main>
</body>
</html>
</xsl:template>
</xsl:stylesheet>
