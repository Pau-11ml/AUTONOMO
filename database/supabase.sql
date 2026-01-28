create table predictions (
  id bigint generated always as identity primary key,
  ph float8,
  hardness float8,
  solids float8,
  chloramines float8,
  sulfate float8,
  conductivity float8,
  organic_carbon float8,
  trihalomethanes float8,
  turbidity float8,
  prediction int,
  created_at timestamp with time zone default now()
);
