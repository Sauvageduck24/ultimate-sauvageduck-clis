# NHTSA vPIC

Decode a 17-character VIN using the public official NHTSA vPIC API. Vehicles not registered in the United States may have incomplete data.

```powershell
nhtsa decode 1HGCM82633A004352 --year 2003 --json
```

Source: https://vpic.nhtsa.dot.gov/api/. vPIC is mainly populated from manufacturers that report U.S. vehicle data.
