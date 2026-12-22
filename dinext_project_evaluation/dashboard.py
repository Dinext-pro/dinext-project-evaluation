"""Default navigation and personal lists contributed to Dinext."""

CARDS = (
	{
		"section": "Project Management",
		"element_type": "Workspace",
		"target": "Скоринг проектов",
		"label": "Project Scoring",
		"description": "Project evaluation hub: scorecards in progress, review or approval, gate failures, scoring profiles, and portfolio reporting.",
		"icon": "quality",
	},
)


def provide():
	return {
		"priority": 20,
		"sources": {"Dinext": {"items": CARDS}},
	}
