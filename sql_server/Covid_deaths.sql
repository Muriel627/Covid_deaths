USE Covid_deaths;
GO

IF OBJECT_ID('PercentPopulationVaccinated', 'U') IS NOT NULL DROP TABLE PercentPopulationVaccinated

CREATE TABLE PercentPopulationVaccinated(
	Continent varchar(255),
	Location varchar(255),
	Date datetime,
	Population numeric,
	New_vaccinations numeric,
	RollingPeopleVaccinated numeric
);

INSERT INTO PercentPopulationVaccinated
SELECT dea.continent, dea.location, dea.date, dea.population, vac.new_vaccinations, 
	SUM(CONVERT(bigint, vac.new_vaccinations)) OVER (Partition by dea.Location ORDER BY CAST(dea.location AS VARCHAR(250)), CAST(dea.Date AS DATETIME)) as RollingPeopleVaccinated
	FROM Staging_Deaths dea
	JOIN Staging_Vaccinations vac
	ON dea.location=vac.location
	AND dea.date=vac.date
	WHERE dea.continent IS NOT NULL
