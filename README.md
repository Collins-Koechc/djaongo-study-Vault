# Campus Study Vault

A multi-user Django study notes web application featuring Many-to-Many tagging, keyword search across titles and content, and full CRUD editing.

## Completed Features
- [x] Note and Tag models with ForeignKey user ownership and ManyToManyField relationships
- [x] Full CRUD (Create, Read, Update via instance=, and Delete)
- [x] Multi-field search using Django Q objects (	itle__icontains | content__icontains)
- [x] Tag filtering (?tag=) and user authentication
