def admission_email_template(name: str, status: str):
    
    if status == "approved":
        color = "#16a34a"  # green
        title = "Admission Approved"
        message = """
        Congratulations! Your admission has been approved.
        We are happy to welcome you to our school.
        """
    else:
        color = "#dc2626"  # red
        title = "Admission Not Approved"
        message = """
        We regret to inform you that your admission application was not approved.
        You may contact the school for more details.
        """

    html = f"""
    <div style="font-family: Arial, sans-serif; background:#f4f4f4; padding:20px;">
        <div style="max-width:600px; margin:auto; background:white; border-radius:10px; overflow:hidden;">

            <div style="background:{color}; padding:20px; text-align:center; color:white;">
                <h1 style="margin:0;">Bright Future School</h1>
            </div>

            <div style="padding:30px;">
                <h2 style="color:{color};">{title}</h2>

                <p>Dear <b>{name}</b>,</p>

                <p style="font-size:15px; line-height:1.6;">
                    {message}
                </p>

                <hr style="margin:20px 0;" />

                <p style="font-size:14px; color:#555;">
                    Regards,<br/>
                    <b>Admission Office</b><br/>
                    Bright Future School
                </p>
            </div>

        </div>
    </div>
    """

    return html