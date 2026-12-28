// tts-comparison — tiny static server for the audition player (unique port 2476).
// Same serving pattern as the sumba-bisa LAN server. Run: deno run -A <this file>

const root = `${Deno.env.get('HOME')}/Projects/vibes/tts-comparison/auditions`

const MIME: Record<string, string> = {
	'.html': 'text/html; charset=utf-8',
	'.mp3': 'audio/mpeg',
	'.wav': 'audio/wav',
	'.json': 'application/json',
}

Deno.serve({ port: 2476, hostname: '127.0.0.1' }, async (request) => {
	const pathname = decodeURIComponent(new URL(request.url).pathname)
	const relative = pathname.split('/').filter((s) => s !== '' && s !== '.' && s !== '..').join('/')
	const target = new URL(relative === '' ? 'index.html' : relative, `file://${root}/`)
	try {
		const bytes = await Deno.readFile(target)
		const dot = target.pathname.lastIndexOf('.')
		return new Response(bytes, {
			headers: { 'content-type': MIME[target.pathname.slice(dot).toLowerCase()] ?? 'application/octet-stream' },
		})
	} catch {
		return new Response('not found', { status: 404 })
	}
})