class EmailProvider:
    async def send_email_verification(self, to: str, verify_link: str) -> None:
        # impl SMTP / provider (Sendgrid, Mailgun...)
        ...
