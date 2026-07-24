# API Documentation

## Candidates

`GET /api/candidates`

Returns all candidates.

`GET /api/candidates/search?query=python`

Searches candidates by name or skill.

## Companies

`GET /api/companies`

Returns all company job descriptions.

## Recommendations

`POST /api/recommendations/from-prompt`

Request:

```json
{
  "prompt": "Recommend candidates for a GenAI Developer role with Python and RAG."
}
```

Response includes extracted requirements, ranked candidates, scores, gaps, and
candidate explanations.

