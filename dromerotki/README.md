# Dromerotki

Rotki helper contract for querying Aerodrome/Velodrome pool information.

## Running Tests

### Local tests (unit tests)

```bash
mox test
```

### Live chain tests (requires fork)

```bash
# Test against Optimism fork
mox test --network optimism --fork -m requires_network

# Test against Base fork
mox test --network base --fork -m requires_network
```

## Deployment

Deploy to a local development network:

```bash
mox run deploy
```

_For documentation, please run `mox --help` or visit [the Moccasin documentation](https://cyfrin.github.io/moccasin)_
