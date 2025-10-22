# 🚀 PunLink Quick Start

Get up and running in under 2 minutes!

## The Fastest Way (Docker Compose)

```bash
docker-compose up -d
```

Visit http://localhost:5000 and start making punny URLs!

## Example API Calls

### Make a Punny URL
```bash
curl -X POST http://localhost:5000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://youtube.com"}'
```

### Make an Absurdly Long URL
```bash
curl -X POST http://localhost:5000/lengthen \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "super_long": true}'
```

### Surprise Me!
```bash
curl -X POST http://localhost:5000/surprise \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com"}'
```

## Test Your URLs

Once created, just visit:
```bash
http://localhost:5000/{your-slug}
```

For example:
```bash
curl -L http://localhost:5000/taco-bout-it
```

## View Stats

```bash
# In browser
http://localhost:5000/stats

# As JSON
curl http://localhost:5000/api/stats
```

## Stop the App

```bash
docker-compose down
```

That's it! Now go make some terrible puns! 🌮
