import citiesData from "./sudan_cities.csv?raw";

export interface City {
  code: string;
  name_en: string;
  name_ar: string;
}

let cachedCities: City[] | null = null;

export function loadCities(): City[] {
  if (cachedCities) return cachedCities;

  const lines = citiesData.trim().split("\n");
  const cities: City[] = [];

  for (let i = 1; i < lines.length; i++) {
    const line = lines[i]?.trim();
    if (!line) continue;
    const [code, name_en, name_ar] = line.split(",");
    cities.push({
      code: code ?? "",
      name_en: name_en ?? "",
      name_ar: name_ar ?? "",
    });
  }

  cachedCities = cities;
  return cities;
}

export function getCityDisplayName(code: string, locale: "en" | "ar"): string {
  const cities = loadCities();
  const city = cities.find((c) => c.code === code);
  if (!city) return code;
  return locale === "ar" ? city.name_ar : city.name_en;
}
