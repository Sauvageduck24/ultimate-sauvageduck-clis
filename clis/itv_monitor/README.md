# ITV Monitor CLI

`itv-monitor diff OLD.csv NEW.csv --json` reports appointments present only in the newer local export. Both CSV files require `provider,station,date,time`. It does not poll websites or book appointments.
