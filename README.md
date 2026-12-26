# Fontes

*Plain-language posts, straight from the sources.*

Fontes is an open-source, self-hostable, multi-tenant engine that drafts short legal blog posts grounded only in primary sources (court opinions, statutes, regulations), verifies every citation and claim before a person sees it, and publishes only what an attorney approves.

> Status: early design. Not ready for use.

## How it works

1. **Pitch:** new opinions and law changes become one-line topic pitches.
2. **Draft:** posts are written only from fetched sources; every legal claim is tagged to its source passage.
3. **Verify:** code checks (citations resolve, quotes match, names appear in sources) plus an independent model check of each claim. Drafts that fail are held back automatically.
4. **Approve:** attorneys get a weekly digest: Approve, Fix, or Reject. Fix comments trigger targeted revisions that are re-verified.
5. **Publish:** only approved versions are published to the firm's site.

## Architecture (planned)

- Engine: run-and-exit tasks on AWS Fargate
- API: AWS Lambda (Function URL)
- Admin panel: static app on S3 + CloudFront, Cognito sign-in
- State: DynamoDB (on-demand) + S3
- Infrastructure: Terraform module, configured by variables
- Multi-tenant from day one; a self-hosted deployment is simply one with your own tenants

## License

Fontes is licensed under the [GNU Affero General Public License v3.0](LICENSE).

Contributions require agreeing to a Contributor License Agreement; see [CONTRIBUTING.md](CONTRIBUTING.md).
