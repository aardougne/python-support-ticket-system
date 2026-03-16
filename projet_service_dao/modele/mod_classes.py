class SupportRequest:
    def __init__(
        self,
        id,
        employee_name,
        birth_date,
        issue_type,
        description,
        machine_name,
        os_user,
        status
    ):
        self.id = id
        self.employee_name = employee_name
        self.birth_date = birth_date
        self.issue_type = issue_type
        self.description = description
        self.machine_name = machine_name
        self.os_user = os_user
        self.status = status

    def __str__(self):
        return (
            f'{self.id} {self.employee_name} '
            f'{self.issue_type} {self.status} '
            f'{self.machine_name}, {self.os_user}'
        )
