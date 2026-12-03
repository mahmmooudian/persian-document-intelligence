
SELECT
    p.person_id,
    p.name AS person_name,

    COUNT(
        DISTINCT o.organisation_id
    ) AS organisation_count,

    GROUP_CONCAT(
        DISTINCT o.name
    ) AS organisations,

    GROUP_CONCAT(
        DISTINCT r.source_file
    ) AS source_documents

FROM people AS p

JOIN relationships AS r
    ON r.source_id = p.person_id

JOIN organisations AS o
    ON o.organisation_id = r.target_id

WHERE r.relationship_type IN (
    'holds_position',
    'represents'
)

GROUP BY
    p.person_id,
    p.name

HAVING
    COUNT(
        DISTINCT o.organisation_id
    ) > 1

ORDER BY
    organisation_count DESC,
    person_name;
